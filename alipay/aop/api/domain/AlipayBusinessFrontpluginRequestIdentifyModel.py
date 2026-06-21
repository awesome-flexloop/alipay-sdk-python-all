#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessFrontpluginRequestIdentifyModel(AlipayModel):
    operator_id: Optional[str] = None
    operator_master_id: Optional[str] = None
    operator_type: Optional[str] = None
    params: Optional[str] = None
    plugin_id: Optional[str] = None
    service_id: Optional[str] = None
