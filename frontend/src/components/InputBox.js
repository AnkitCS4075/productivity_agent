import React from 'react';
import { MdSend } from 'react-icons/md';

function InputBox({ value, onChange, disabled, placeholder }) {
  return (
    <div className="input-box">
      <input
        type="text"
        value={value}
        onChange={onChange}
        disabled={disabled}
        placeholder={placeholder}
        onKeyPress={(e) => {
          if (e.key === 'Enter' && !disabled) {
            e.currentTarget.form?.dispatchEvent(new Event('submit', { bubbles: true }));
          }
        }}
      />
      <button type="submit" disabled={disabled}>
        <MdSend style={{ marginRight: '5px' }} />
        Send
      </button>
    </div>
  );
}

export default InputBox;
