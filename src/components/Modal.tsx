interface ModalProps {
  visible: boolean;
  title: string;
  content: React.ReactNode;
  buttonText: string;
  onClose: () => void;
}

export default function Modal({ visible, title, content, buttonText, onClose }: ModalProps) {
  if (!visible) return null;

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <h2>{title}</h2>
        </div>
        <div className="modal-body">
          {content}
        </div>
        <div className="modal-footer">
          <button className="modal-button" onClick={onClose}>
            {buttonText}
          </button>
        </div>
      </div>
    </div>
  );
}
