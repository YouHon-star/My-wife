package org.wifemanager.app.adapter;

import android.content.Context;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.recyclerview.widget.RecyclerView;

import org.wifemanager.app.R;
import org.wifemanager.app.model.Wife;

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
    }

    private List<Wife> data = new ArrayList<>();
    private final OnWifeAction action;
    private final Context context;

    public WifeAdapter(Context context, OnWifeAction action) {
        this.context = context;
        this.action = action;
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

    static class VH extends RecyclerView.ViewHolder {
        TextView tvName, tvInfo, tvNotes;
        Button btnFav, btnEdit, btnDelete;

        VH(@NonNull View itemView) {
            super(itemView);
            tvName = itemView.findViewById(R.id.tv_name);
            tvInfo = itemView.findViewById(R.id.tv_info);
            tvNotes = itemView.findViewById(R.id.tv_notes);
            btnFav = itemView.findViewById(R.id.btn_fav);
            btnEdit = itemView.findViewById(R.id.btn_edit);
            btnDelete = itemView.findViewById(R.id.btn_delete);
        }
    }
}
