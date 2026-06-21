#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthQuickhireSyncModel(AlipayModel):
    recruit_code_id: Optional[str] = None
    service_id: Optional[str] = None
    sync_status: Optional[str] = None
