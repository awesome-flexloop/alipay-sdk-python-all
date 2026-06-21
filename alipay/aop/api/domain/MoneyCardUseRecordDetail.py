#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BillFeeInfo import BillFeeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MoneyCardUseRecordDetail(AlipayModel):
    amount: Optional[str] = None
    bill_fee_info_list: Optional[List[BillFeeInfo]] = None
    biz_type: Optional[str] = None
    card_id: Optional[str] = None
    cash: Optional[str] = None
    create_time: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    owner_open_id: Optional[str] = None
    owner_uid: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_time: Optional[str] = None
    sell_rel_shop_id: Optional[str] = None
    sell_shop_id: Optional[str] = None
    trade_no: Optional[str] = None
    trade_pid: Optional[str] = None
    use_amount: Optional[str] = None
    use_rel_shop_id: Optional[str] = None
    use_shop_id: Optional[str] = None
    use_shop_name: Optional[str] = None
    use_shop_note: Optional[str] = None
    user_id: Optional[str] = None
