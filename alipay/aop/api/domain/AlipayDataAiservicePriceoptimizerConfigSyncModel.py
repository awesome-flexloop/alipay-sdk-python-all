#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataAiservicePriceoptimizerConfigSyncModel(AlipayModel):
    app_version: Optional[str] = None
    biz_time: Optional[str] = None
    op_content: Optional[str] = None
    operate_type: Optional[str] = None
    product_type: Optional[str] = None
    scene_code: Optional[str] = None
    service_name: Optional[str] = None
    trade_channel: Optional[str] = None
