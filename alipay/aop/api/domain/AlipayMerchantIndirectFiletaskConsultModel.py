#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantIndirectFiletaskConsultModel(AlipayModel):
    biz_params: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_type: Optional[str] = None
    file_id: Optional[str] = None
    source_pid: Optional[str] = None
