#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperateContext import OperateContext
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailWmsWorkBatchqueryModel(AlipayModel):
    gmt_finished_from: Optional[str] = None
    gmt_finished_to: Optional[str] = None
    notice_out_biz_no: Optional[str] = None
    notice_out_biz_type: Optional[str] = None
    operate_context: Optional[OperateContext] = None
    operator: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
    warehouse_code: Optional[str] = None
    work_type: Optional[str] = None
