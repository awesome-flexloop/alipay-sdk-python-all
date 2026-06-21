#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IdentityParam import IdentityParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozIdentificationUserWebInitializeModel(AlipayModel):
    biz_id: Optional[str] = None
    extern_param: Optional[str] = None
    identity_param: Optional[IdentityParam] = None
    metainfo: Optional[str] = None
