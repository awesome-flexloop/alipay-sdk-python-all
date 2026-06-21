#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthcaPrescriptionpicApproveModel(AlipayModel):
    id_card_no: Optional[str] = None
    name: Optional[str] = None
    pharmacist_code: Optional[str] = None
    pic_file_id: Optional[str] = None
    sign_mark_text: Optional[str] = None
    sign_name_file_id: Optional[str] = None
    sign_name_size: Optional[str] = None
    sign_name_x: Optional[str] = None
    sign_name_y: Optional[str] = None
