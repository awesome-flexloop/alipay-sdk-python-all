#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InterTradeApprovalWorkflowOperateLogVO import InterTradeApprovalWorkflowOperateLogVO
from alipay.aop.api.domain.InterTradeFileInfoVO import InterTradeFileInfoVO
from alipay.aop.api.domain.ParticipantInfoVO import ParticipantInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContractStartInfoOpenApiVO(AlipayModel):
    accept_diff_others: Optional[str] = None
    accept_diff_others_explain: Optional[str] = None
    amount_type: Optional[str] = None
    anti_participants: Optional[List[ParticipantInfoVO]] = None
    applicant_date: Optional[str] = None
    backdate_report_file: Optional[List[InterTradeFileInfoVO]] = None
    committer: Optional[str] = None
    contract_amount_cent: Optional[str] = None
    contract_amount_currency: Optional[str] = None
    contract_amount_extra: Optional[str] = None
    contract_amount_to_cny: Optional[str] = None
    contract_category: Optional[str] = None
    contract_name: Optional[str] = None
    contract_no: Optional[str] = None
    contract_status: Optional[str] = None
    contract_valid_type: Optional[str] = None
    dept_id: Optional[str] = None
    end_date: Optional[str] = None
    files: Optional[List[InterTradeFileInfoVO]] = None
    invoice_type: Optional[str] = None
    is_frame_contract: Optional[str] = None
    limit_business_area: Optional[str] = None
    limit_business_area_explain: Optional[str] = None
    limit_cooperate: Optional[str] = None
    limit_cooperate_explain: Optional[str] = None
    lose_effect_method: Optional[str] = None
    main_contract_no: Optional[str] = None
    payment_party: Optional[str] = None
    predict_amount_in_year_cent: Optional[str] = None
    predict_amount_in_year_currency: Optional[str] = None
    predict_amount_in_year_extra: Optional[str] = None
    predict_amount_in_year_to_cny: Optional[str] = None
    price_type: Optional[str] = None
    price_type_explain: Optional[str] = None
    rate: Optional[str] = None
    remark: Optional[str] = None
    self_participants: Optional[List[ParticipantInfoVO]] = None
    start_date: Optional[str] = None
    take_effect_method: Optional[str] = None
    template_protocol: Optional[str] = None
    template_protocol_explain: Optional[str] = None
    trade_type: Optional[str] = None
    workflow_log_list: Optional[List[InterTradeApprovalWorkflowOperateLogVO]] = None
