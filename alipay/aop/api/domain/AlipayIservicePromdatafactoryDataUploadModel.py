#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DataSyncRequest import DataSyncRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIservicePromdatafactoryDataUploadModel(AlipayModel):
    data: Optional[List[DataSyncRequest]] = None
    tenant: Optional[str] = None
