#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnvVar import EnvVar
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Env(AlipayModel):
    billing_model: Optional[str] = None
    cloudbase_api_gateway_ak: Optional[str] = None
    cloudbase_api_gateway_sk: Optional[str] = None
    description: Optional[str] = None
    env_id: Optional[str] = None
    env_vars: Optional[List[EnvVar]] = None
    name: Optional[str] = None
    pkg_create_time: Optional[str] = None
    pkg_expiration_time: Optional[str] = None
    region: Optional[str] = None
    resource_pkg_status: Optional[str] = None
    status: Optional[str] = None
    workspace_pkg_name: Optional[str] = None
