#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalServicepackageListQueryModel(AlipayModel):
    is_purchased: Optional[str] = None
    lead_doctor_id: Optional[str] = None
    package_id_list: Optional[str] = None
