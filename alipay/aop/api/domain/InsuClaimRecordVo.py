#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsuClaimRecordVo(AlipayModel):
    accident_date: Optional[str] = None
    accident_reason: Optional[str] = None
    claim_no: Optional[str] = None
    close_date: Optional[str] = None
    err_code: Optional[str] = None
    err_msg: Optional[str] = None
    fallback_date: Optional[str] = None
    fallback_reason: Optional[str] = None
    insurant_birthday: Optional[str] = None
    insurant_id_code: Optional[str] = None
    insurant_id_type: Optional[str] = None
    insurant_name: Optional[str] = None
    insurant_sex: Optional[str] = None
    insurant_type: Optional[str] = None
    insure_name: Optional[str] = None
    is_submit: Optional[str] = None
    notice_download_url: Optional[str] = None
    paid_amount: Optional[str] = None
    refuse_mark: Optional[str] = None
    refuse_reason: Optional[str] = None
    register_date: Optional[str] = None
    relate_birth_date: Optional[str] = None
    relate_insurant_id_code: Optional[str] = None
    relate_insurant_id_type: Optional[str] = None
    relate_insurant_name: Optional[str] = None
    relate_sex: Optional[str] = None
    report_biz_no: Optional[str] = None
    report_date: Optional[str] = None
    report_no: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = None
    supplier_id: Optional[str] = None
    sync_method: Optional[str] = None
