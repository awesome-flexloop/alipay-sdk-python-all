#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DidMethodInfo import DidMethodInfo
from alipay.aop.api.domain.SelfSignInfo import SelfSignInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityProdIifaaDidTriggerModel(AlipayModel):
    action: Optional[str] = None
    alias: Optional[str] = None
    did: Optional[str] = None
    methods: Optional[str] = None
    pro_version: Optional[str] = None
    self_sign_info: Optional[List[SelfSignInfo]] = None
    sign_document: Optional[str] = None
    sign_methods: Optional[List[DidMethodInfo]] = None
