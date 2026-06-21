#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPrescriptionPdfModifyModel(AlipayModel):
    prescription_id: Optional[str] = None
    signed_prsc_pdf_url: Optional[str] = None
    store_code: Optional[str] = None
