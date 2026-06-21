#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPrescriptionReviewSyncModel(AlipayModel):
    out_pharmacist_code: Optional[str] = None
    out_pharmacist_name: Optional[str] = None
    pharmacist_code: Optional[str] = None
    prescription_code: Optional[str] = None
    prescription_id: Optional[str] = None
    reject_reason: Optional[str] = None
    review_result: Optional[str] = None
    signed_prsc_pdf_url: Optional[str] = None
    signed_prsc_pic_url: Optional[str] = None
    store_code: Optional[str] = None
