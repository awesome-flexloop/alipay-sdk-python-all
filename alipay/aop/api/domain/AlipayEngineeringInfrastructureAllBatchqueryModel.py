#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEngineeringInfrastructureAllBatchqueryModel(AlipayModel):
    app_name: Optional[str] = None
    begin: Optional[str] = None
    end: Optional[str] = None
    key_code: Optional[str] = None
    limit: Optional[str] = None
