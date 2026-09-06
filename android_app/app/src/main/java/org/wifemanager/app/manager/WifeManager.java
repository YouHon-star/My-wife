package org.wifemanager.app.manager;

import android.content.Context;

import org.json.JSONArray;
import org.json.JSONObject;
import org.wifemanager.app.model.Wife;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.nio.charset.StandardCharsets;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.Collections;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Random;

/**
 * 老婆信息管理器：负责数据的增删改查与本地 JSON 持久化。
 */
public class WifeManager {
    private static WifeManager instance;
    private final Map<String, Wife> wifeMap = new LinkedHashMap<>();
    private final Context appContext;

    private WifeManager(Context context) {
        this.appContext = context.getApplicationContext();
        loadDefaults();
        loadFromStorage();
    }

    public static synchronized WifeManager getInstance(Context context) {
        if (instance == null) {
            instance = new WifeManager(context);
        }
        return instance;
    }

    /** 预设数据（首次启动或存储为空时使用） */
    private void loadDefaults() {
        if (!wifeMap.isEmpty()) return;
        addWifeInternal("第五人格", "克洛伊", 27, "8.25",
                "有品位的奢侈品,高档食物", "求生者", true);
        addWifeInternal("崩坏三", "丽塔", 22, "3.1",
                "完美的料理,干净的工作环境", "女武神·暗蔷薇", true);
        addWifeInternal("赛马娘", "米浴", 6, "3.5",
                "蓝蔷薇,美好的事物", "伤心一击的黑色马娘", false);
    }

    private void addWifeInternal(String ip, String name, int old, String birthday,
                                 String love, String notes, boolean favorite) {
        if (wifeMap.containsKey(name)) return;
        wifeMap.put(name, new Wife(ip, name, old, birthday, love, notes, favorite));
    }

    /** 添加老婆。返回 (是否成功, 提示消息)。 */
    public String[] addWife(String ip, String name, String oldStr, String birthday,
                            String love, String notes, boolean favorite, String image) {
        if (name == null || name.trim().isEmpty()) {
            return new String[]{"0", "姓名不能为空"};
        }
        if (wifeMap.containsKey(name)) {
            return new String[]{"0", name + " 的信息已存在"};
        }
        int old;
        try {
            old = Integer.parseInt(oldStr.trim());
        } catch (NumberFormatException e) {
            return new String[]{"0", "年龄必须是数字"};
        }
        Wife w = new Wife(ip == null ? "" : ip.trim(), name, old,
                birthday == null ? "" : birthday.trim(),
                love == null ? "" : love.trim(),
                notes == null ? "" : notes.trim(), favorite);
        if (image != null) w.setImage(image);
        wifeMap.put(name, w);
        saveToStorage();
        return new String[]{"1", name + " 已添加"};
    }

    /** 更新老婆信息 */
    public String[] updateWife(String oldName, String ip, String name, String oldStr,
                               String birthday, String love, String notes, boolean favorite,
                               String image) {
        if (name == null || name.trim().isEmpty()) {
            return new String[]{"0", "姓名不能为空"};
        }
        if (wifeMap.containsKey(name) && !name.equals(oldName)) {
            return new String[]{"0", name + " 已存在"};
        }
        int old;
        try {
            old = Integer.parseInt(oldStr.trim());
        } catch (NumberFormatException e) {
            return new String[]{"0", "年龄必须是数字"};
        }
        Wife w = wifeMap.remove(oldName);
        if (w == null) {
            return new String[]{"0", "未找到 " + oldName};
        }
        w.setIp(ip == null ? "" : ip.trim());
        w.setName(name);
        w.setOld(old);
        w.setBirthday(birthday == null ? "" : birthday.trim());
        w.setLove(love == null ? "" : love.trim());
        w.setNotes(notes == null ? "" : notes.trim());
        w.setFavorite(favorite);
        if (image != null) w.setImage(image);
        wifeMap.put(name, w);
        saveToStorage();
        return new String[]{"1", name + " 已更新"};
    }

    /** 删除老婆信息 */
    public String[] deleteWifeByName(String targetName) {
        if (wifeMap.remove(targetName) != null) {
            saveToStorage();
            return new String[]{"1", targetName + " 已删除"};
        }
        return new String[]{"0", "未找到 " + targetName};
    }

    public Wife getWife(String name) {
        return wifeMap.get(name);
    }

    public List<Wife> getAllWives() {
        return new ArrayList<>(wifeMap.values());
    }

    public int getWifeCount() {
        return wifeMap.size();
    }

    public List<Wife> getFavorites() {
        List<Wife> result = new ArrayList<>();
        for (Wife w : wifeMap.values()) {
            if (w.isFavorite()) result.add(w);
        }
        return result;
    }

    public List<Wife> searchWives(String keyword) {
        if (keyword == null || keyword.trim().isEmpty()) return getAllWives();
        String kw = keyword.trim().toLowerCase(Locale.ROOT);
        List<Wife> result = new ArrayList<>();
        for (Wife w : wifeMap.values()) {
            if (w.getName().toLowerCase(Locale.ROOT).contains(kw)
                    || w.getIp().toLowerCase(Locale.ROOT).contains(kw)
                    || w.getLove().toLowerCase(Locale.ROOT).contains(kw)
                    || w.getNotes().toLowerCase(Locale.ROOT).contains(kw)) {
                result.add(w);
            }
        }
        return result;
    }

    public void toggleFavorite(String name) {
        Wife w = wifeMap.get(name);
        if (w != null) {
            w.setFavorite(!w.isFavorite());
            saveToStorage();
        }
    }

    public Wife getRandomWife() {
        if (wifeMap.isEmpty()) return null;
        List<Wife> list = new ArrayList<>(wifeMap.values());
        return list.get(new Random().nextInt(list.size()));
    }

    /** 按 IP 来源分组 */
    public Map<String, List<Wife>> getCategories() {
        Map<String, List<Wife>> map = new LinkedHashMap<>();
        for (Wife w : wifeMap.values()) {
            map.computeIfAbsent(w.getIp(), k -> new ArrayList<>()).add(w);
        }
        return map;
    }

    /** 按生日倒计时排序（倒计时为 -1 的排最后） */
    public List<Wife> getBirthdaySorted() {
        List<Wife> list = getAllWives();
        Collections.sort(list, new Comparator<Wife>() {
            @Override
            public int compare(Wife a, Wife b) {
                int c1 = a.getBirthdayCountdown();
                int c2 = b.getBirthdayCountdown();
                int a1 = c1 < 0 ? 9999 : c1;
                int b1 = c2 < 0 ? 9999 : c2;
                return Integer.compare(a1, b1);
            }
        });
        return list;
    }

    /** 未来 days 天内的生日（含今天） */
    public List<Object[]> getUpcomingBirthdays(int days) {
        List<Object[]> result = new ArrayList<>();
        for (Wife w : wifeMap.values()) {
            int cd = w.getBirthdayCountdown();
            if (cd >= 0 && cd <= days) {
                result.add(new Object[]{w, cd});
            }
        }
        Collections.sort(result, new Comparator<Object[]>() {
            @Override
            public int compare(Object[] a, Object[] b) {
                return Integer.compare((int) a[1], (int) b[1]);
            }
        });
        return result;
    }

    /** 喜好偏好统计 */
    public Map<String, Integer> getLoveStats() {
        Map<String, Integer> counts = new LinkedHashMap<>();
        for (Wife w : wifeMap.values()) {
            String raw = w.getLove().replace("，", ",");
            String[] items = raw.split(",");
            for (String item : items) {
                String t = item.trim();
                if (!t.isEmpty()) {
                    counts.put(t, counts.getOrDefault(t, 0) + 1);
                }
            }
        }
        // 按次数降序排序
        List<Map.Entry<String, Integer>> list = new ArrayList<>(counts.entrySet());
        Collections.sort(list, new Comparator<Map.Entry<String, Integer>>() {
            @Override
            public int compare(Map.Entry<String, Integer> a, Map.Entry<String, Integer> b) {
                return b.getValue() - a.getValue();
            }
        });
        Map<String, Integer> sorted = new LinkedHashMap<>();
        for (Map.Entry<String, Integer> e : list) {
            sorted.put(e.getKey(), e.getValue());
        }
        return sorted;
    }

    /** 年龄统计 */
    public float[] getAgeStats() {
        List<Wife> list = getAllWives();
        if (list.isEmpty()) return new float[]{0, 0, 0};
        int min = Integer.MAX_VALUE, max = Integer.MIN_VALUE, sum = 0;
        for (Wife w : list) {
            min = Math.min(min, w.getOld());
            max = Math.max(max, w.getOld());
            sum += w.getOld();
        }
        return new float[]{min, max, (float) sum / list.size()};
    }

    /** 按指定关键词排序（用于列表页） */
    public List<Wife> sortWives(String key) {
        List<Wife> list = getAllWives();
        Collections.sort(list, new Comparator<Wife>() {
            @Override
            public int compare(Wife a, Wife b) {
                switch (key) {
                    case "age":
                        return Integer.compare(a.getOld(), b.getOld());
                    case "birthday":
                        return a.getBirthday().compareTo(b.getBirthday());
                    default:
                        return a.getName().compareTo(b.getName());
                }
            }
        });
        return list;
    }

    // ==========================================
    // 本地 JSON 持久化
    // ==========================================

    private File getDataFile() {
        return new File(appContext.getFilesDir(), "wives_data.json");
    }

    // ==========================================
    // 头像图片存储
    // ==========================================

    /** 头像图片存储目录 */
    public File getImagesDir() {
        File dir = new File(appContext.getFilesDir(), "images");
        if (!dir.exists()) dir.mkdirs();
        return dir;
    }

    /** 根据文件名获取图片完整路径；不存在返回 null */
    public File getImageFile(String filename) {
        if (filename == null || filename.isEmpty()) return null;
        File f = new File(getImagesDir(), filename);
        return f.exists() ? f : null;
    }

    /** 将外部图片内容复制到 images 目录，返回生成的文件名；失败返回空字符串 */
    public String copyImageToStorage(String sourcePath) {
        if (sourcePath == null || sourcePath.isEmpty()) return "";
        try {
            java.io.File src = new java.io.File(sourcePath);
            if (!src.exists()) return "";
            String ext = ".jpg";
            String name = src.getName().toLowerCase(Locale.ROOT);
            if (name.endsWith(".png")) ext = ".png";
            else if (name.endsWith(".webp")) ext = ".webp";
            else if (name.endsWith(".gif")) ext = ".gif";
            else if (name.endsWith(".bmp")) ext = ".bmp";
            String filename = java.util.UUID.randomUUID().toString().substring(0, 8) + ext;
            java.io.File dest = new File(getImagesDir(), filename);
            java.io.FileInputStream in = new java.io.FileInputStream(src);
            java.io.FileOutputStream out = new java.io.FileOutputStream(dest);
            byte[] buf = new byte[8192];
            int len;
            while ((len = in.read(buf)) != -1) {
                out.write(buf, 0, len);
            }
            in.close();
            out.close();
            return filename;
        } catch (Exception e) {
            e.printStackTrace();
            return "";
        }
    }

    public void saveToStorage() {
        try {
            synchronized (wifeMap) {
                JSONArray arr = new JSONArray();
                for (Wife w : wifeMap.values()) {
                    arr.put(w.toJson());
                }
                FileOutputStream fos = new FileOutputStream(getDataFile());
                fos.write(arr.toString().getBytes(StandardCharsets.UTF_8));
                fos.close();
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    public void loadFromStorage() {
        File file = getDataFile();
        if (!file.exists()) return;
        try {
            FileInputStream fis = new FileInputStream(file);
            byte[] bytes = new byte[(int) file.length()];
            fis.read(bytes);
            fis.close();
            String content = new String(bytes, StandardCharsets.UTF_8);
            JSONArray arr = new JSONArray(content);
            for (int i = 0; i < arr.length(); i++) {
                Wife w = Wife.fromJson(arr.getJSONObject(i));
                wifeMap.put(w.getName(), w);
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
