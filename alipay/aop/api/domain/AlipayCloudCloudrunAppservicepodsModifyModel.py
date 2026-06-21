#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunAppservicepodsModifyModel(AlipayModel):
    app_service_name: Optional[str] = None
    env_id: Optional[str] = None
    host_name: Optional[str] = None
    pod_name: Optional[str] = None
    pod_uuid: Optional[str] = None
