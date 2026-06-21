#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountUserinfoUseridQueryModel(AlipayModel):
    biz_from: Optional[str] = None
    biz_type: Optional[str] = None
    qr_code: Optional[str] = None
