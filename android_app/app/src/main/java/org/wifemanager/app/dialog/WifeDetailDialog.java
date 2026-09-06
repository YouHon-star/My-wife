package org.wifemanager.app.dialog;

import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.os.AsyncTask;
import android.os.Bundle;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.appcompat.content.res.AppCompatResources;
import androidx.fragment.app.DialogFragment;

import org.wifemanager.app.R;
import org.wifemanager.app.manager.WifeManager;
import org.wifemanager.app.model.Wife;

import java.io.File;

/**
 * 老婆详情对话框：显示头像 + 完整信息。
 */
public class WifeDetailDialog extends DialogFragment {

    private final Wife wife;

    public WifeDetailDialog(Wife wife) {
        this.wife = wife;
    }

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater, @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {
        View view = inflater.inflate(R.layout.dialog_wife_detail, container, false);

        getDialog().setTitle(R.string.btn_detail_title);

        ImageView ivAvatar = view.findViewById(R.id.iv_detail_avatar);
        TextView tvName = view.findViewById(R.id.tv_detail_name);
        TextView tvIp = view.findViewById(R.id.tv_detail_ip);
        TextView tvInfo = view.findViewById(R.id.tv_detail_info);

        // 姓名
        tvName.setText((wife.isFavorite() ? "★ " : "") + wife.getName());

        // IP 来源
        tvIp.setText("IP/来源: " + wife.getIp());

        // 详细信息
        String notes = wife.getNotes() == null || wife.getNotes().isEmpty()
                ? getString(R.string.detail_no_notes) : wife.getNotes();
        tvInfo.setText(
                "年龄: " + wife.getOld() + " 岁\n" +
                "生日: " + wife.getBirthday() + "\n" +
                "喜好: " + wife.getLove() + "\n" +
                "收藏: " + (wife.isFavorite() ? "★ 是" : "☆ 否") + "\n" +
                "备注: " + notes);

        // 头像
        File imgFile = WifeManager.getInstance(requireContext()).getImageFile(wife.getImage());
        if (imgFile != null) {
            new LoadImageTask(ivAvatar).execute(imgFile);
        }

        // 关闭按钮
        view.findViewById(R.id.btn_detail_close).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                dismiss();
            }
        });

        return view;
    }

    /** 异步加载大图 */
    private static class LoadImageTask extends AsyncTask<File, Void, Bitmap> {
        private final ImageView iv;

        LoadImageTask(ImageView iv) {
            this.iv = iv;
        }

        @Override
        protected Bitmap doInBackground(File... files) {
            try {
                BitmapFactory.Options opts = new BitmapFactory.Options();
                opts.inJustDecodeBounds = true;
                BitmapFactory.decodeFile(files[0].getAbsolutePath(), opts);
                int sample = 1;
                while (opts.outWidth / sample > 1024 || opts.outHeight / sample > 1024) {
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
            if (bitmap != null) {
                iv.setImageBitmap(bitmap);
            } else {
                iv.setImageDrawable(AppCompatResources.getDrawable(iv.getContext(), R.drawable.ic_avatar_placeholder));
            }
        }
    }
}
