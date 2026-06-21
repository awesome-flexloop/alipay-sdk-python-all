#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIotfmCheckbindQueryModel(AlipayModel):
    ftoken: Optional[str] = None
    open_id: Optional[str] = None
    other_open_id: Optional[str] = None
    other_user_id: Optional[str] = None
    term_sn: Optional[str] = None
    tmnl_sn: Optional[str] = None
    user_id: Optional[str] = None
