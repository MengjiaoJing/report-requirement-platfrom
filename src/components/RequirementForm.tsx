import { useState } from 'react';
import Modal from './Modal';

interface ReportRequirementForm {
  isNewReport: '' | '是' | '否';
  reportName: string;
  isNewField: '' | '是' | '否';
  fieldName: string;
  fieldLogic: string;
}

const initialFormData: ReportRequirementForm = {
  isNewReport: '',
  reportName: '',
  isNewField: '',
  fieldName: '',
  fieldLogic: '',
};

export default function RequirementForm() {
  const [formData, setFormData] = useState<ReportRequirementForm>(initialFormData);
  const [errors, setErrors] = useState<string[]>([]);
  const [showSuccessModal, setShowSuccessModal] = useState(false);
  const [showErrorModal, setShowErrorModal] = useState(false);

  const validateForm = (): string[] => {
    const validationErrors: string[] = [];

    if (!formData.isNewReport) {
      validationErrors.push('是否新增报表不能为空');
    }

    if (!formData.reportName.trim()) {
      validationErrors.push('报表名称不能为空');
    }

    if (!formData.isNewField) {
      validationErrors.push('是否新增字段不能为空');
    }

    if (!formData.fieldName.trim()) {
      validationErrors.push('字段名称不能为空');
    }

    if (!formData.fieldLogic.trim()) {
      validationErrors.push('字段的取数逻辑不能为空');
    }

    return validationErrors;
  };

  const handleSubmit = () => {
    const validationErrors = validateForm();
    
    if (validationErrors.length > 0) {
      setErrors(validationErrors);
      setShowErrorModal(true);
    } else {
      setShowSuccessModal(true);
    }
  };

  const handleReset = () => {
    setFormData(initialFormData);
    setShowErrorModal(false);
    setShowSuccessModal(false);
  };

  const handleInputChange = (field: keyof ReportRequirementForm, value: string) => {
    setFormData((prev) => ({ ...prev, [field]: value }));
  };

  return (
    <div className="form-container">
      <div className="form-card">
        <div className="form-title-section">
          <h1 className="main-title">经营报表需求提交平台</h1>
          <p className="subtitle">请填写经营报表相关需求信息，带 * 的字段为必填项</p>
        </div>

        <form className="requirement-form" onSubmit={(e) => e.preventDefault()}>
          <div className="form-item">
            <label className="form-label">
              是否新增报表 <span className="required">*</span>
            </label>
            <div className="radio-group">
              <label className="radio-label">
                <input
                  type="radio"
                  name="isNewReport"
                  value="是"
                  checked={formData.isNewReport === '是'}
                  onChange={() => handleInputChange('isNewReport', '是')}
                />
                <span>是</span>
              </label>
              <label className="radio-label">
                <input
                  type="radio"
                  name="isNewReport"
                  value="否"
                  checked={formData.isNewReport === '否'}
                  onChange={() => handleInputChange('isNewReport', '否')}
                />
                <span>否</span>
              </label>
            </div>
          </div>

          <div className="form-item">
            <label className="form-label">
              报表名称 <span className="required">*</span>
            </label>
            <input
              type="text"
              className="form-input"
              placeholder="请输入报表名称"
              value={formData.reportName}
              onChange={(e) => handleInputChange('reportName', e.target.value)}
            />
          </div>

          <div className="form-item">
            <label className="form-label">
              是否新增字段 <span className="required">*</span>
            </label>
            <div className="radio-group">
              <label className="radio-label">
                <input
                  type="radio"
                  name="isNewField"
                  value="是"
                  checked={formData.isNewField === '是'}
                  onChange={() => handleInputChange('isNewField', '是')}
                />
                <span>是</span>
              </label>
              <label className="radio-label">
                <input
                  type="radio"
                  name="isNewField"
                  value="否"
                  checked={formData.isNewField === '否'}
                  onChange={() => handleInputChange('isNewField', '否')}
                />
                <span>否</span>
              </label>
            </div>
          </div>

          <div className="form-item">
            <label className="form-label">
              字段名称 <span className="required">*</span>
            </label>
            <input
              type="text"
              className="form-input"
              placeholder="请输入字段名称"
              value={formData.fieldName}
              onChange={(e) => handleInputChange('fieldName', e.target.value)}
            />
          </div>

          <div className="form-item">
            <label className="form-label">
              字段的取数逻辑 <span className="required">*</span>
            </label>
            <textarea
              className="form-textarea"
              placeholder="请描述字段的取数逻辑，例如数据来源、计算公式、统计口径、筛选条件等"
              value={formData.fieldLogic}
              onChange={(e) => handleInputChange('fieldLogic', e.target.value)}
              rows={4}
            />
          </div>

          <div className="form-actions">
            <button type="button" className="btn btn-primary" onClick={handleSubmit}>
              提交需求
            </button>
            <button type="button" className="btn btn-secondary" onClick={handleReset}>
              重置
            </button>
          </div>
        </form>
      </div>

      <Modal
        visible={showErrorModal}
        title="提交失败"
        content={
          <div>
            <p>请完善以下必填信息：</p>
            <ul className="error-list">
              {errors.map((error, index) => (
                <li key={index}>- {error}</li>
              ))}
            </ul>
          </div>
        }
        buttonText="知道了"
        onClose={() => setShowErrorModal(false)}
      />

      <Modal
        visible={showSuccessModal}
        title="提交成功"
        content={<p>需求提交成功</p>}
        buttonText="确定"
        onClose={() => setShowSuccessModal(false)}
      />
    </div>
  );
}
