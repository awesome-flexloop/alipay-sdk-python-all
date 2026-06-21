#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayInstructCloudBindModel(AlipayModel):
    n_sn: Optional[str] = None
    pairing_code: Optional[str] = None
    pos_id: Optional[str] = None
    store_name: Optional[str] = None
