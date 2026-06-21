#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BccEventDetail import BccEventDetail
from alipay.aop.api.domain.BccSubjectDetail import BccSubjectDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmContractDetail(AlipayModel):
    cancel_operator: Optional[str] = None
    cancel_supported: Optional[str] = None
    contract_content: Optional[str] = None
    contract_no: Optional[str] = None
    contract_principal_desc: Optional[str] = None
    contract_principal_logo: Optional[str] = None
    contract_status: Optional[str] = None
    event_detail: Optional[List[BccEventDetail]] = None
    ext_info: Optional[str] = None
    fufilment_callback_url: Optional[str] = None
    fufilment_cnt: Optional[str] = None
    fufilment_desc: Optional[str] = None
    fufilment_end_time: Optional[str] = None
    fufilment_period_type: Optional[str] = None
    fufilment_start_time: Optional[str] = None
    gmt_accept: Optional[str] = None
    gmt_cancel: Optional[str] = None
    gmt_due: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_valid: Optional[str] = None
    item_end_time: Optional[str] = None
    item_no: Optional[str] = None
    item_start_time: Optional[str] = None
    offer_creater_id: Optional[str] = None
    offer_creater_name: Optional[str] = None
    offer_creater_type: Optional[str] = None
    offer_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_content_no: Optional[str] = None
    sign_principal_id: Optional[str] = None
    sign_principal_type: Optional[str] = None
    subjects: Optional[List[BccSubjectDetail]] = None
