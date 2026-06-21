#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GovOrgServiceDTO(AlipayModel):
    channel: Optional[str] = None
    city_code: Optional[str] = None
    desc: Optional[str] = None
    logo: Optional[str] = None
    name: Optional[str] = None
    out_service_id: Optional[str] = None
    run_status: Optional[str] = None
    supplier: Optional[str] = None
    url: Optional[str] = None
