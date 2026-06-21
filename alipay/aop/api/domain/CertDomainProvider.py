#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AcmeKeyConfig import AcmeKeyConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CertDomainProvider(AlipayModel):
    acme_key_configs: Optional[List[AcmeKeyConfig]] = None
    display_name: Optional[str] = None
    name: Optional[str] = None
