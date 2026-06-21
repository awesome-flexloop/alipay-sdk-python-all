#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudrunObjectstorageDirectoryBatchqueryModel(AlipayModel):
    assume_token: Optional[str] = None
    env: Optional[str] = None
    file_id_list: Optional[str] = None
    next_token: Optional[str] = None
    page_size: Optional[str] = None
    parent_directory: Optional[str] = None
    prefix: Optional[str] = None
