#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OcpCloudSqlDumpTaskRes import OcpCloudSqlDumpTaskRes
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DumpPageRes(AlipayModel):
    list: Optional[List[OcpCloudSqlDumpTaskRes]] = None
    total_count: Optional[str] = None
