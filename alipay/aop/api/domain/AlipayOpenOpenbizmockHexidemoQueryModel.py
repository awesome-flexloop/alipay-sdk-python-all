#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.JsonParamDemo import JsonParamDemo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOpenbizmockHexidemoQueryModel(AlipayModel):
    child_nodes: Optional[JsonParamDemo] = None
    file_param: Optional[str] = None
    mock_name: Optional[str] = None
    open_id: Optional[str] = None
    other_open_id: Optional[str] = None
    other_user_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    pattern_param: Optional[str] = None
    req_num: Optional[str] = None
    res: Optional[str] = None
    user_id: Optional[str] = None
