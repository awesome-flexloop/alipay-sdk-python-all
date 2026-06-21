#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayCodecAcodeCertExpireModel(AlipayModel):
    biz_id: Optional[str] = None
    institution_type: Optional[str] = None
    time: Optional[str] = None
