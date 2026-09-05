package org.wifemanager.app.fragments;

import android.os.Bundle;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.Fragment;

import org.wifemanager.app.R;
import org.wifemanager.app.model.Wife;
import org.wifemanager.app.manager.WifeManager;

import java.util.List;

/**
 * 生日日历页：按时间排序展示所有生日。
 */
public class BirthdayFragment extends Fragment {

    public static BirthdayFragment newInstance() {
        return new BirthdayFragment();
    }

    @Nullable
    @Override
    public View onCreateView(@NonNull LayoutInflater inflater, @Nullable ViewGroup container,
                             @Nullable Bundle savedInstanceState) {
        View view = inflater.inflate(R.layout.fragment_birthday, container, false);
        LinearLayout containerLayout = view.findViewById(R.id.birthday_container);

        WifeManager mgr = WifeManager.getInstance(requireContext());
        List<Wife> wives = mgr.getBirthdaySorted();

        if (wives.isEmpty()) {
            TextView tv = new TextView(requireContext());
            tv.setText(R.string.no_data);
            tv.setTextColor(getResources().getColor(R.color.text_dim, null));
            tv.setTextSize(14);
            containerLayout.addView(tv);
            return view;
        }

        for (Wife w : wives) {
            int cd = w.getBirthdayCountdown();
            int statusColor;
            String status;
            if (cd == 0) {
                status = getString(R.string.status_today);
                statusColor = R.color.pink;
            } else if (cd > 0 && cd <= 7) {
                status = getString(R.string.status_soon);
                statusColor = R.color.orange;
            } else if (cd > 0 && cd <= 30) {
                status = getString(R.string.status_recent);
                statusColor = R.color.yellow;
            } else {
                status = getString(R.string.status_later);
                statusColor = R.color.text_dim;
            }

            LinearLayout card = new LinearLayout(requireContext());
            card.setOrientation(LinearLayout.HORIZONTAL);
            int pad = dp(12);
            card.setPadding(pad, pad, pad, pad);
            card.setBackgroundResource(R.drawable.bg_card);
            LinearLayout.LayoutParams clp =
                    new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT,
                            ViewGroup.LayoutParams.WRAP_CONTENT);
            clp.setMargins(0, dp(4), 0, dp(4));
            card.setLayoutParams(clp);

            addWeightedText(card, w.getName() + " (" + w.getIp() + ")", 0.40f, R.color.text, false, Gravity.START);
            addWeightedText(card, w.getBirthday(), 0.20f, R.color.text, false, Gravity.CENTER);
            addWeightedText(card, cd >= 0 ? cd + "天" : "-", 0.15f, R.color.text, false, Gravity.CENTER);
            addWeightedText(card, status, 0.20f, statusColor, true, Gravity.CENTER);

            containerLayout.addView(card);
        }

        return view;
    }

    private void addWeightedText(LinearLayout parent, String text, float weight,
                                 int colorRes, boolean bold, int gravity) {
        TextView tv = new TextView(requireContext());
        tv.setText(text);
        tv.setTextSize(11);
        tv.setTextColor(getResources().getColor(colorRes, null));
        if (bold) tv.setTypeface(android.graphics.Typeface.DEFAULT_BOLD);
        tv.setGravity(gravity | Gravity.CENTER_VERTICAL);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, weight);
        tv.setLayoutParams(lp);
        parent.addView(tv);
    }

    private int dp(int v) {
        return (int) (getResources().getDisplayMetrics().density * v);
    }
}
