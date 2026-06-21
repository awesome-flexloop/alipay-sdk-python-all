#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataMedicalrecordSyncModel(AlipayModel):
    delete_flag: Optional[str] = None
    medical_record_id: Optional[str] = None
    private_flag: Optional[str] = None
