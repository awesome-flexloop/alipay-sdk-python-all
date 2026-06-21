#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectFiletaskSubmitModel(AlipayModel):
    biz_scene: Optional[str] = None
    biz_type: Optional[str] = None
    file_id: Optional[str] = None
    source_pid: Optional[str] = None
