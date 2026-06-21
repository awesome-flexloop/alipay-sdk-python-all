#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiTenantInfo(AlipayModel):
    status: Optional[str] = None
    tenant_desc: Optional[str] = None
    tenant_name: Optional[str] = None
    tnt_inst_id: Optional[str] = None
