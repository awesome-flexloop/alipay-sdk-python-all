#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DatabaseTable import DatabaseTable
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OcpCloudSqlDumpTaskRes(AlipayModel):
    cloud_instance_arn: Optional[str] = None
    database_table_info: Optional[List[DatabaseTable]] = None
    description: Optional[str] = None
    download_url: Optional[str] = None
    expire_time: Optional[str] = None
    file_size: Optional[str] = None
    id: Optional[str] = None
    status: Optional[str] = None
    user_name: Optional[str] = None
