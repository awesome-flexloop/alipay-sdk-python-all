#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LtBidAskLevelDTO import LtBidAskLevelDTO
from alipay.aop.api.domain.LtOrderDTO import LtOrderDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LtSnapshotDTO(AlipayModel):
    after_market_amount: Optional[str] = None
    after_market_buy_orders: Optional[List[LtOrderDTO]] = None
    after_market_buy_volume: Optional[str] = None
    after_market_price: Optional[str] = None
    after_market_sell_orders: Optional[List[LtOrderDTO]] = None
    after_market_sell_volume: Optional[str] = None
    after_market_trade_time: Optional[str] = None
    after_market_trading_phase: Optional[str] = None
    after_market_transactions: Optional[str] = None
    after_market_volume: Optional[str] = None
    amount: Optional[str] = None
    asks: Optional[List[LtBidAskLevelDTO]] = None
    belong_day: Optional[str] = None
    bids: Optional[List[LtBidAskLevelDTO]] = None
    big_order_volume: Optional[str] = None
    change_percent: Optional[str] = None
    change_price: Optional[str] = None
    change_price_status: Optional[str] = None
    channel_exchange: Optional[str] = None
    channel_level: Optional[str] = None
    close_price: Optional[str] = None
    date: Optional[str] = None
    down_price: Optional[str] = None
    high_price: Optional[str] = None
    iopv: Optional[str] = None
    iopv_tm_1: Optional[str] = None
    limit_state: Optional[str] = None
    low_price: Optional[str] = None
    market_state: Optional[str] = None
    market_state_desc: Optional[str] = None
    max_buy_limit_price: Optional[str] = None
    max_sell_limit_price: Optional[str] = None
    min_buy_limit_price: Optional[str] = None
    min_sell_limit_price: Optional[str] = None
    name: Optional[str] = None
    open_price: Optional[str] = None
    premium_rate: Optional[str] = None
    previous_close: Optional[str] = None
    price: Optional[str] = None
    range_percent: Optional[str] = None
    situation: Optional[str] = None
    snapshot_date: Optional[str] = None
    suspension_state: Optional[str] = None
    symbol: Optional[str] = None
    tick_size: Optional[str] = None
    time_zone: Optional[str] = None
    total_ask_volume: Optional[str] = None
    total_bid_volume: Optional[str] = None
    trade_state: Optional[str] = None
    up_price: Optional[str] = None
    volume: Optional[str] = None
    weighted_ask_price: Optional[str] = None
    weighted_bid_price: Optional[str] = None
