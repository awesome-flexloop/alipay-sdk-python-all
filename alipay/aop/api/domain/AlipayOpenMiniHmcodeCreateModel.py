#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniHmcodeCreateModel(AlipayModel):
    describe: Optional[str] = None
    hm_bg_color: Optional[str] = None
    hm_front_color: Optional[str] = None
    query_param: Optional[str] = None
    url_param: Optional[str] = None
