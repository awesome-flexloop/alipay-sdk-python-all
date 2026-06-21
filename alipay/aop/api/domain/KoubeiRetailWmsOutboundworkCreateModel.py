#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.domain.WorkDetail import WorkDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsOutboundworkCreateModel(AlipayModel):
    ext_info: Optional[str] = None
    notice_order_id: Optional[str] = None
    operate_context: Optional[OperateContext] = None
    out_biz_no: Optional[str] = None
    remark: Optional[str] = None
    work_details: Optional[List[WorkDetail]] = None
