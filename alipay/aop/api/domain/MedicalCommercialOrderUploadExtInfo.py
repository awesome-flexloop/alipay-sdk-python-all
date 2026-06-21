#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicalCommercialOrderUploadAmountDetail import MedicalCommercialOrderUploadAmountDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalCommercialOrderUploadExtInfo(AlipayModel):
    discount_amount: Optional[str] = None
    expense_details: Optional[List[MedicalCommercialOrderUploadAmountDetail]] = None
    goods_type: Optional[str] = None
    medical_examination_user: Optional[str] = None
    mrch_pid: Optional[str] = None
    org_id: Optional[str] = None
    org_name: Optional[str] = None
    pay_time: Optional[str] = None
    pay_way: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_note: Optional[str] = None
    report_url: Optional[str] = None
    scene_code: Optional[str] = None
    source_channel: Optional[str] = None
    store_address: Optional[str] = None
    store_name: Optional[str] = None
    write_off_details: Optional[List[MedicalCommercialOrderUploadAmountDetail]] = None
