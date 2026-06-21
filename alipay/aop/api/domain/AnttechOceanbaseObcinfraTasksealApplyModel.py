#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObcinfraTasksealApplyModel(AlipayModel):
    deploy_cloud: Optional[str] = None
    id: Optional[str] = None
    x_boss_env: Optional[str] = None
