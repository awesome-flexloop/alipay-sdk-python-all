#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AmlAssetRecord(AlipayModel):
    active_date: Optional[str] = None
    lid: Optional[str] = None
    open_id: Optional[str] = None
    uid: Optional[str] = None
    value: Optional[str] = None
