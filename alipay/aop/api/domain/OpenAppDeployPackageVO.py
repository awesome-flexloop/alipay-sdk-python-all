#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenAppDeployPackageVO(AlipayModel):
    deploy_version: Optional[str] = None
    mini_app_id: Optional[str] = None
    package_url: Optional[str] = None
    plugin_url: Optional[str] = None
