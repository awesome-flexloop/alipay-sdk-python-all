#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ServiceExtInfoMap import ServiceExtInfoMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgentServiceInfo(AlipayModel):
    ext_infos: Optional[ServiceExtInfoMap] = None
    link_url: Optional[str] = None
    logo: Optional[str] = None
    priority: Optional[str] = None
    scm_info: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
