#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtendParams import ExtendParams
from alipay.aop.api.domain.ZmAuthParams import ZmAuthParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMytestoQueryModel(AlipayModel):
    auth: Optional[ZmAuthParams] = None
    extend_params: Optional[ExtendParams] = None
