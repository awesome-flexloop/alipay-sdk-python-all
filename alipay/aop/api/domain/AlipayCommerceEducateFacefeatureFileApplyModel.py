#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateFacefeatureFileApplyModel(AlipayModel):
    biz_code: Optional[str] = None
    feature_version: Optional[str] = None
    file_date: Optional[str] = None
    file_type: Optional[str] = None
    institution_id: Optional[str] = None
    isv_name: Optional[str] = None
