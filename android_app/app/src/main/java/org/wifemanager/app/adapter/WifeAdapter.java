package org.wifemanager.app.adapter;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.os.AsyncTask;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.appcompat.content.res.AppCompatResources;
import androidx.recyclerview.widget.RecyclerView;

import org.wifemanager.app.R;
import org.wifemanager.app.model.Wife;
import org.wifemanager.app.manager.WifeManager;

import java.io.File;
import java.util.ArrayList;
import java.util.List;

/**
 * 老婆列表 RecyclerView 适配器
 */
public class WifeAdapter extends RecyclerView.Adapter<WifeAdapter.VH> {

    public interface OnWifeAction {
        void onToggleFavorite(Wife wife);
        void onEdit(Wife wife);
        void onDelete(Wife wife);
        void onDetail(Wife wife);
    }

    private List<Wife> data = new ArrayList<>();
    private final OnWifeAction action;
    private final Context context;
    private final WifeManager manager;

    public WifeAdapter(Context context, OnWifeAction action) {
        this.context = context;
        this.action = action;
        this.manager = WifeManager.getInstance(context);
    }

    public void setData(List<Wife> list) {
        this.data = list != null ? list : new ArrayList<>();
        notifyDataSetChanged();
    }

    @NonNull
    @Override
    public VH onCreateViewHolder(@NonNull ViewGroup parent, int viewType) {
        View v = LayoutInflater.from(parent.getContext())
                .inflate(R.layout.item_wife, parent, false);
        return new VH(v);
    }

    @Override
    public void onBindViewHolder(@NonNull VH holder, int position) {
        Wife w = data.get(position);

        // 头像（异步加载，避免卡顿）
        holder.ivAvatar.setTag(w.getImage());
        File imgFile = manager.getImageFile(w.getImage());
        holder.ivAvatar.setImageDrawable(AppCompatResources.getDrawable(context, R.drawable.ic_avatar_placeholder));
        if (imgFile != null) {
            new LoadAvatarTask(holder.ivAvatar, w.getImage()).execute(imgFile);
        }

        // 名称（收藏显示星号）
        String name = (w.isFavorite() ? "★ " : "") + w.getName();
        holder.tvName.setText(name);
        holder.tvName.setTextColor(context.getResources().getColor(
                w.isFavorite() ? R.color.accent : R.color.text, null));

        int cd = w.getBirthdayCountdown();
        String cdText = cd >= 0 ? " | 倒计时:" + cd + "天" : "";
        String info = w.getIp() + " | " + w.getOld() + "岁 | " + w.getBirthday() + cdText
                + " | 喜好: " + w.getLove();
        holder.tvInfo.setText(info);

        if (w.getNotes() != null && !w.getNotes().isEmpty()) {
            holder.tvNotes.setVisibility(View.VISIBLE);
            holder.tvNotes.setText("备注: " + w.getNotes());
        } else {
            holder.tvNotes.setVisibility(View.GONE);
        }

        holder.itemView.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                action.onDetail(w);
            }
        });

        holder.btnFav.setText(w.isFavorite() ? "★" : "☆");
        holder.btnFav.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                action.onToggleFavorite(w);
            }
        });
        holder.btnEdit.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                action.onEdit(w);
            }
        });
        holder.btnDelete.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                action.onDelete(w);
            }
        });
    }

    @Override
    public int getItemCount() {
        return data.size();
    }

    /** 异步加载头像，避免在主线程读取大图 */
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
                // 采样压缩到 120x120 以内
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

    static class VH extends RecyclerView.ViewHolder {
        ImageView ivAvatar;
        TextView tvName, tvInfo, tvNotes;
        Button btnFav, btnEdit, btnDelete;

        VH(@NonNull View itemView) {
            super(itemView);
            ivAvatar = itemView.findViewById(R.id.iv_avatar);
            tvName = itemView.findViewById(R.id.tv_name);
            tvInfo = itemView.findViewById(R.id.tv_info);
            tvNotes = itemView.findViewById(R.id.tv_notes);
            btnFav = itemView.findViewById(R.id.btn_fav);
            btnEdit = itemView.findViewById(R.id.btn_edit);
            btnDelete = itemView.findViewById(R.id.btn_delete);
        }
    }
}

