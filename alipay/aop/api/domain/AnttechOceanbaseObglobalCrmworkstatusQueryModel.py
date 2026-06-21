#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalCrmworkstatusQueryModel(AlipayModel):
    crm_query_worker_suspended_status_request: Optional[str] = None
