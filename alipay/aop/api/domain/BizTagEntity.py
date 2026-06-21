#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizTagExtParams import BizTagExtParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizTagEntity(AlipayModel):
    biz_tag_ext_params: Optional[BizTagExtParams] = None
    name: Optional[str] = None
