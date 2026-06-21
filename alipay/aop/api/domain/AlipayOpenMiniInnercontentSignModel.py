#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SignContentBodyRequest import SignContentBodyRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnercontentSignModel(AlipayModel):
    content_list: Optional[List[SignContentBodyRequest]] = None
    inst_code: Optional[str] = None
    mini_app_id: Optional[str] = None
