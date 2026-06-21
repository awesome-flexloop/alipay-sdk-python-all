#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DrugInfoVO import DrugInfoVO
from alipay.aop.api.domain.PrescReview import PrescReview
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrscVO(AlipayModel):
    channel: Optional[str] = None
    create_time: Optional[str] = None
    depart_name: Optional[str] = None
    diagnosis: Optional[str] = None
    drug_info_list: Optional[List[DrugInfoVO]] = None
    gender: Optional[str] = None
    instruction: Optional[str] = None
    patient_age: Optional[str] = None
    patient_id_no: Optional[str] = None
    patient_name: Optional[str] = None
    patient_phone_no: Optional[str] = None
    prescri_review: Optional[PrescReview] = None
    prsc_biz_type: Optional[str] = None
    rx_code: Optional[str] = None
    rx_doc_name: Optional[str] = None
    rx_id: Optional[str] = None
    rx_pdf: Optional[str] = None
    rx_picture: Optional[str] = None
    rx_status: Optional[str] = None
    seller_key: Optional[str] = None
    store_code: Optional[str] = None
    update_time: Optional[str] = None
