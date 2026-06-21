#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageDirectoryDeleteModel(AlipayModel):
    assume_token: Optional[str] = None
    env: Optional[str] = None
    file_id_list: Optional[str] = None
