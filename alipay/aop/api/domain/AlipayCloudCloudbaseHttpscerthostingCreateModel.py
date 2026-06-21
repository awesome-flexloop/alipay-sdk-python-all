#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AcmeKeyConfig import AcmeKeyConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseHttpscerthostingCreateModel(AlipayModel):
    acme_key_configs: Optional[List[AcmeKeyConfig]] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    description: Optional[str] = None
    domain: Optional[str] = None
    domain_provider: Optional[str] = None
    domain_type: Optional[str] = None
    name: Optional[str] = None
    open: Optional[str] = None
