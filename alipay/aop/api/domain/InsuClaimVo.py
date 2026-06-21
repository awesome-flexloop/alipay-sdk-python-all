#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ClaimAttachmentUrlVo import ClaimAttachmentUrlVo
from alipay.aop.api.domain.InsuClaimAttachmentVo import InsuClaimAttachmentVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuClaimVo(AlipayModel):
    accident_date: Optional[str] = None
    accident_reason: Optional[str] = None
    attachment_url: Optional[str] = None
    claim_attachment_url_vo: Optional[ClaimAttachmentUrlVo] = None
    claim_attachment_vo: Optional[InsuClaimAttachmentVo] = None
    claim_flag: Optional[str] = None
    contact_email: Optional[str] = None
    employee_id: Optional[str] = None
    insurant_birthday: Optional[str] = None
    insurant_id_code: Optional[str] = None
    insurant_id_type: Optional[str] = None
    insurant_name: Optional[str] = None
    insurant_sex: Optional[str] = None
    insurant_type: Optional[str] = None
    is_submit: Optional[str] = None
    pay_account_bank: Optional[str] = None
    pay_account_no: Optional[str] = None
    pay_name: Optional[str] = None
    pay_type: Optional[str] = None
    pay_type_code: Optional[str] = None
    relate_birth_date: Optional[str] = None
    relate_insurant_id_code: Optional[str] = None
    relate_insurant_id_type: Optional[str] = None
    relate_insurant_name: Optional[str] = None
    relate_sex: Optional[str] = None
    report_amount: Optional[str] = None
    report_biz_no: Optional[str] = None
    report_no: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
