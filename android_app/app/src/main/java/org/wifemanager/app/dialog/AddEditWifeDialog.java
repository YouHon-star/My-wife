package org.wifemanager.app.dialog;

import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.net.Uri;
import android.os.AsyncTask;
import android.os.Bundle;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.CheckBox;
import android.widget.EditText;
import android.widget.ImageView;
import android.widget.Toast;

import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.appcompat.content.res.AppCompatResources;
import androidx.fragment.app.DialogFragment;

import org.wifemanager.app.R;
import org.wifemanager.app.fragments.WifeListFragment;
import org.wifemanager.app.manager.WifeManager;
import org.wifemanager.app.model.Wife;

import java.io.File;

/**
 * 添加 / 编辑老婆信息的对话框。
 */
public class AddEditWifeDialog extends DialogFragment {

    private Wife existingWife; // 为 null 表示添加
    private WifeListFragment callback;

    private EditText etName, etIp, etAge, etBirthday, etLove, etNotes;
    private CheckBox cbFavorite;
    private ImageView ivAvatar;

    private WifeManager manager;
    private String selectedImage = ""; // 当前已保存的图片文件名

    // 图片选择器（从相册选取）
    private final ActivityResultLauncher<String> imagePicker =
            registerForActivityResult(new ActivityResultContracts.GetContent(), uri -> {
                if (uri != null) {
                    handleImagePicked(uri);
                }
            });

    /** 展示对话框：wife 为 null 时是添加模式 */
    public static void show(androidx.fragment.app.FragmentManager fm, Wife wife, WifeListFragment callback) {
        AddEditWifeDialog dlg = new AddEditWifeDialog();
        dlg.existingWife = wife;
        dlg.callback = callback;
        dlg.show(fm, "add_edit_wife");
    }

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater, @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {
        View view = inflater.inflate(R.layout.dialog_add_edit_wife, container, false);

        manager = WifeManager.getInstance(requireContext());
        etName = view.findViewById(R.id.et_name);
        etIp = view.findViewById(R.id.et_ip);
        etAge = view.findViewById(R.id.et_age);
        etBirthday = view.findViewById(R.id.et_birthday);
        etLove = view.findViewById(R.id.et_love);
        etNotes = view.findViewById(R.id.et_notes);
        cbFavorite = view.findViewById(R.id.cb_favorite);
        ivAvatar = view.findViewById(R.id.iv_form_avatar);

        // 编辑模式：填充数据
        if (existingWife != null) {
            getDialog().setTitle(R.string.form_edit_title);
            etName.setText(existingWife.getName());
            etIp.setText(existingWife.getIp());
            etAge.setText(String.valueOf(existingWife.getOld()));
            etBirthday.setText(existingWife.getBirthday());
            etLove.setText(existingWife.getLove());
            etNotes.setText(existingWife.getNotes());
            cbFavorite.setChecked(existingWife.isFavorite());
            selectedImage = existingWife.getImage();
            loadAvatarPreview();
        } else {
            getDialog().setTitle(R.string.form_add_title);
            showPlaceholderAvatar();
        }

        // 图片选择 / 移除
        view.findViewById(R.id.btn_select_image).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                imagePicker.launch("image/*");
            }
        });
        view.findViewById(R.id.btn_remove_image).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                selectedImage = "";
                showPlaceholderAvatar();
            }
        });

        Button btnCancel = view.findViewById(R.id.btn_cancel);
        Button btnSave = view.findViewById(R.id.btn_save);

        btnCancel.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { dismiss(); }
        });
        btnSave.setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { save(); }
        });

        return view;
    }

    private void handleImagePicked(Uri uri) {
        // 获取真实文件路径并复制到本地存储
        String realPath = getRealPathFromUri(uri);
        String filename = manager.copyImageToStorage(realPath);
        if (filename != null && !filename.isEmpty()) {
            selectedImage = filename;
            loadAvatarPreview();
        } else {
            Toast.makeText(requireContext(), "图片读取失败", Toast.LENGTH_SHORT).show();
        }
    }

    private String getRealPathFromUri(Uri uri) {
        try {
            String[] proj = {android.provider.MediaStore.Images.Media.DATA};
            android.database.Cursor cursor = requireContext().getContentResolver()
                    .query(uri, proj, null, null, null);
            if (cursor != null) {
                int idx = cursor.getColumnIndexOrThrow(android.provider.MediaStore.Images.Media.DATA);
                cursor.moveToFirst();
                String path = cursor.getString(idx);
                cursor.close();
                if (path != null) return path;
            }
            // 兜底：复制 uri 到缓存文件
            File cacheFile = new File(requireContext().getCacheDir(), "picked_" + System.currentTimeMillis() + ".jpg");
            java.io.InputStream in = requireContext().getContentResolver().openInputStream(uri);
            java.io.FileOutputStream out = new java.io.FileOutputStream(cacheFile);
            byte[] buf = new byte[8192];
            int len;
            while ((len = in.read(buf)) != -1) out.write(buf, 0, len);
            in.close();
            out.close();
            return cacheFile.getAbsolutePath();
        } catch (Exception e) {
            return null;
        }
    }

    private void loadAvatarPreview() {
        File imgFile = manager.getImageFile(selectedImage);
        if (imgFile != null) {
            ivAvatar.setTag(selectedImage);
            new LoadAvatarTask(ivAvatar, selectedImage).execute(imgFile);
        } else {
            showPlaceholderAvatar();
        }
    }

    private void showPlaceholderAvatar() {
        ivAvatar.setImageDrawable(AppCompatResources.getDrawable(requireContext(), R.drawable.ic_avatar_placeholder));
    }

    private void save() {
        String name = etName.getText().toString().trim();
        String ip = etIp.getText().toString().trim();
        String ageStr = etAge.getText().toString().trim();
        String birthday = etBirthday.getText().toString().trim();
        String love = etLove.getText().toString().trim();
        String notes = etNotes.getText().toString().trim();
        boolean favorite = cbFavorite.isChecked();

        String[] result;
        if (existingWife == null) {
            result = manager.addWife(ip, name, ageStr, birthday, love, notes, favorite, selectedImage);
        } else {
            result = manager.updateWife(existingWife.getName(), ip, name, ageStr, birthday, love, notes, favorite, selectedImage);
        }

        Toast.makeText(requireContext(), result[1], Toast.LENGTH_SHORT).show();
        if ("1".equals(result[0])) {
            if (callback != null) callback.onDataChanged();
            dismiss();
        }
    }

    /** 异步加载头像到 ImageView */
    private static class LoadAvatarTask extends AsyncTask<File, Void, Bitmap> {
        private final ImageView iv;
        private final String tag;

        LoadAvatarTask(ImageView iv, String tag) {
            this.iv = iv;
            this.tag = tag;
        }

        @Override
        protected Bitmap doInBackground(File... files) {
            try {
                BitmapFactory.Options opts = new BitmapFactory.Options();
                opts.inJustDecodeBounds = true;
                BitmapFactory.decodeFile(files[0].getAbsolutePath(), opts);
                int sample = 1;
                while (opts.outWidth / sample > 240 || opts.outHeight / sample > 240) {
                    sample *= 2;
                }
                opts.inJustDecodeBounds = false;
                opts.inSampleSize = sample;
                return BitmapFactory.decodeFile(files[0].getAbsolutePath(), opts);
            } catch (Exception e) {
                return null;
            }
        }

        @Override
        protected void onPostExecute(Bitmap bitmap) {
            if (bitmap != null && tag.equals(iv.getTag())) {
                iv.setImageBitmap(bitmap);
            }
        }
    }
}
