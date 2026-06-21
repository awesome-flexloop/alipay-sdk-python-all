#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHealthcaPharmacistsignqrurlCreateModel(AlipayModel):
    id_card_no: Optional[str] = None
    name: Optional[str] = None
    name_style: Optional[str] = None
    pharmacist_code: Optional[str] = None
    request_id: Optional[str] = None
