#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseBcClustergroupQueryModel(AlipayModel):
    cluster_id: Optional[str] = None
    operate_business_id: Optional[str] = None
    tenant_id: Optional[str] = None
