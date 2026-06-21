#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSearchSubservicekeywordApplyModel(AlipayModel):
    config_id: Optional[str] = None
    key_words: Optional[str] = None
    sub_service_code: Optional[str] = None
    target_appid: Optional[str] = None
