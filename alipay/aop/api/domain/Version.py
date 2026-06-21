#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnvVar import EnvVar
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Version(AlipayModel):
    description: Optional[str] = None
    env_vars: Optional[List[EnvVar]] = None
    id: Optional[str] = None
    latest: Optional[str] = None
    max_idle_timeout: Optional[str] = None
    max_req_timeout: Optional[str] = None
    max_retry_time: Optional[str] = None
    name: Optional[str] = None
