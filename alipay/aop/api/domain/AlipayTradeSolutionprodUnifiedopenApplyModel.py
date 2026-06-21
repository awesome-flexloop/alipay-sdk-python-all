#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UniOpenReqItem import UniOpenReqItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeSolutionprodUnifiedopenApplyModel(AlipayModel):
    back_url: Optional[str] = None
    back_url_type: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    open_item_list: Optional[List[UniOpenReqItem]] = None
    out_biz_no: Optional[str] = None
    real_name: Optional[str] = None
    solution_code: Optional[str] = None
    target_logon_id: Optional[str] = None
    target_user_id: Optional[str] = None
    target_user_open_id: Optional[str] = None
