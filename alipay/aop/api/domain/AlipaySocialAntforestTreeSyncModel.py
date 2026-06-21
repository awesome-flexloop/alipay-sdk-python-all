#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntforestTreeSyncModel(AlipayModel):
    account_id: Optional[str] = None
    certificate_id: Optional[str] = None
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
