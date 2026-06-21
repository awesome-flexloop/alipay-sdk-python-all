#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageDirectoryaclModifyModel(AlipayModel):
    acl: Optional[str] = None
    assume_token: Optional[str] = None
    env: Optional[str] = None
    file_id: Optional[str] = None
