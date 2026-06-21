#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseExtensionRedisApplyModel(AlipayModel):
    architecture_type: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    instance_name: Optional[str] = None
    instance_spec: Optional[str] = None
    node_type: Optional[str] = None
    password: Optional[str] = None
    redis_version: Optional[str] = None
    region: Optional[str] = None
    shard_number: Optional[str] = None
