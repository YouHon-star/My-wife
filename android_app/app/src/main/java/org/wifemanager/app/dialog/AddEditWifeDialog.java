package org.wifemanager.app.dialog;

import android.os.Bundle;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.CheckBox;
import android.widget.EditText;
import android.widget.Toast;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;
import androidx.fragment.app.DialogFragment;

import org.wifemanager.app.R;
import org.wifemanager.app.fragments.WifeListFragment;
import org.wifemanager.app.manager.WifeManager;
import org.wifemanager.app.model.Wife;

/**
 * 添加 / 编辑老婆信息的对话框。
 */
public class AddEditWifeDialog extends DialogFragment {

    private Wife existingWife; // 为 null 表示添加
    private WifeListFragment callback;

    private EditText etName, etIp, etAge, etBirthday, etLove, etNotes;
    private CheckBox cbFavorite;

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

        etName = view.findViewById(R.id.et_name);
        etIp = view.findViewById(R.id.et_ip);
        etAge = view.findViewById(R.id.et_age);
        etBirthday = view.findViewById(R.id.et_birthday);
        etLove = view.findViewById(R.id.et_love);
        etNotes = view.findViewById(R.id.et_notes);
        cbFavorite = view.findViewById(R.id.cb_favorite);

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
        } else {
            getDialog().setTitle(R.string.form_add_title);
        }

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

    private void save() {
        WifeManager mgr = WifeManager.getInstance(requireContext());
        String name = etName.getText().toString().trim();
        String ip = etIp.getText().toString().trim();
        String ageStr = etAge.getText().toString().trim();
        String birthday = etBirthday.getText().toString().trim();
        String love = etLove.getText().toString().trim();
        String notes = etNotes.getText().toString().trim();
        boolean favorite = cbFavorite.isChecked();

        String[] result;
        if (existingWife == null) {
            result = mgr.addWife(ip, name, ageStr, birthday, love, notes, favorite);
        } else {
            result = mgr.updateWife(existingWife.getName(), ip, name, ageStr, birthday, love, notes, favorite);
        }

        Toast.makeText(requireContext(), result[1], Toast.LENGTH_SHORT).show();
        if ("1".equals(result[0])) {
            if (callback != null) callback.onDataChanged();
            dismiss();
        }
    }
}
