#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthCloudresumeQueryModel(AlipayModel):
    conn_key: Optional[str] = None
    once_token: Optional[str] = None
