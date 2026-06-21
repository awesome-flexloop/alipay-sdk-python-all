#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthcaPrescriptionpdfApproveModel(AlipayModel):
    id_card_no: Optional[str] = None
    name: Optional[str] = None
    name_style: Optional[str] = None
    pdf_file_id: Optional[str] = None
    pharmacist_code: Optional[str] = None
    request_id: Optional[str] = None
    sign_name_height: Optional[str] = None
    sign_name_width: Optional[str] = None
    sign_name_x: Optional[str] = None
    sign_name_y: Optional[str] = None
