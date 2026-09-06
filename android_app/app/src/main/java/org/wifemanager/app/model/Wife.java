package org.wifemanager.app.model;

import org.json.JSONException;
import org.json.JSONObject;

import java.util.Calendar;

/**
 * 老婆信息数据模型类，用于存储单个角色的所有信息。
 */
public class Wife {
    private String id;
    private String ip;           // 来源 / IP
    private String name;         // 姓名
    private int old;             // 年龄
    private String birthday;     // 生日，格式 "月.日"，如 "8.25"
    private String love;         // 喜好，逗号分隔
    private String notes;        // 备注
    private boolean favorite;    // 是否收藏
    private String image;        // 头像图片文件名（相对 images 目录，空为无图）
    private String createdAt;    // 创建时间

    public Wife(String ip, String name, int old, String birthday, String love,
                String notes, boolean favorite) {
        this.id = java.util.UUID.randomUUID().toString().substring(0, 8);
        this.ip = ip;
        this.name = name;
        this.old = old;
        this.birthday = birthday;
        this.love = love;
        this.notes = notes;
        this.favorite = favorite;
        this.image = "";
        this.createdAt = new java.text.SimpleDateFormat("yyyy-MM-dd HH:mm:ss")
                .format(new java.util.Date());
    }

    public Wife() {
        // 供 JSON 反序列化使用
    }

    /** 序列化为 JSON 对象 */
    public JSONObject toJson() {
        JSONObject obj = new JSONObject();
        try {
            obj.put("id", id);
            obj.put("ip", ip);
            obj.put("name", name);
            obj.put("old", old);
            obj.put("birthday", birthday);
            obj.put("love", love);
            obj.put("notes", notes);
            obj.put("favorite", favorite);
            obj.put("image", image);
            obj.put("created_at", createdAt);
        } catch (JSONException e) {
            e.printStackTrace();
        }
        return obj;
    }

    /** 从 JSON 对象反序列化 */
    public static Wife fromJson(JSONObject obj) {
        Wife w = new Wife();
        w.id = obj.optString("id", "");
        w.ip = obj.optString("ip", "");
        w.name = obj.optString("name", "");
        w.old = obj.optInt("old", 0);
        w.birthday = obj.optString("birthday", "");
        w.love = obj.optString("love", "");
        w.notes = obj.optString("notes", "");
        w.favorite = obj.optBoolean("favorite", false);
        w.image = obj.optString("image", "");
        w.createdAt = obj.optString("created_at", "");
        return w;
    }

    /** 计算生日倒计时天数；无法解析时返回 -1 */
    public int getBirthdayCountdown() {
        try {
            String[] parts = birthday.split("\\.");
            if (parts.length < 2) return -1;
            int m = Integer.parseInt(parts[0].trim());
            int d = Integer.parseInt(parts[1].trim());
            Calendar today = Calendar.getInstance();
            Calendar thisYear = Calendar.getInstance();
            thisYear.set(Calendar.MONTH, m - 1);
            thisYear.set(Calendar.DAY_OF_MONTH, d);
            thisYear.set(Calendar.HOUR_OF_DAY, 0);
            thisYear.set(Calendar.MINUTE, 0);
            thisYear.set(Calendar.SECOND, 0);
            thisYear.set(Calendar.MILLISECOND, 0);
            if (thisYear.before(today)) {
                thisYear.set(Calendar.YEAR, today.get(Calendar.YEAR) + 1);
            }
            long diff = thisYear.getTimeInMillis() - today.getTimeInMillis();
            return (int) (diff / (1000 * 60 * 60 * 24));
        } catch (Exception e) {
            return -1;
        }
    }

    // Getter / Setter
    public String getId() { return id; }
    public void setId(String id) { this.id = id; }
    public String getIp() { return ip; }
    public void setIp(String ip) { this.ip = ip; }
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public int getOld() { return old; }
    public void setOld(int old) { this.old = old; }
    public String getBirthday() { return birthday; }
    public void setBirthday(String birthday) { this.birthday = birthday; }
    public String getLove() { return love; }
    public void setLove(String love) { this.love = love; }
    public String getNotes() { return notes; }
    public void setNotes(String notes) { this.notes = notes; }
    public boolean isFavorite() { return favorite; }
    public void setFavorite(boolean favorite) { this.favorite = favorite; }
    public String getImage() { return image; }
    public void setImage(String image) { this.image = image; }
    public String getCreatedAt() { return createdAt; }
    public void setCreatedAt(String createdAt) { this.createdAt = createdAt; }
}
