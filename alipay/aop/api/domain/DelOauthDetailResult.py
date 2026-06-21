#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DelOauthDetail import DelOauthDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DelOauthDetailResult(AlipayModel):
    details: Optional[List[DelOauthDetail]] = None
